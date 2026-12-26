"""Regressões sem navegador: dependências do cadastro devem falhar cedo."""

import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch

from data.registration import Registration
from pages.register_page import RegisterPage, SiteDependencyError


class TestRegistrationDependencies(unittest.TestCase):
    def setUp(self):
        self.data = Registration()
        self.photo = Path("avatar-sintetico.png")
        self.page = object.__new__(RegisterPage)
        self.page.dependency_status = Mock(return_value={
            "countries": [self.data.country],
            "skills": [self.data.skill],
            "years": [self.data.year],
        })
        self.operations = (
            "fill_identity",
            "set_hobbies",
            "set_birth_date",
            "set_passwords",
            "upload_photo",
            "select_secondary_country",
            "select_languages",
        )
        for operation in self.operations:
            setattr(self.page, operation, Mock())
        self.page.skill = Mock()
        self.page.country = Mock()

    def test_opcoes_obrigatorias_inexistentes_falham_sem_preenchimento(self):
        for missing in ("countries", "skills", "years"):
            with self.subTest(missing=missing):
                for operation in self.operations:
                    getattr(self.page, operation).reset_mock()
                current = self.page.dependency_status.return_value
                self.page.dependency_status.return_value = {
                    key: ([] if key == missing else values)
                    for key, values in current.items()
                }

                with self.assertRaisesRegex(SiteDependencyError, missing):
                    self.page.fill_complete(self.data, self.photo)

                for operation in self.operations:
                    getattr(self.page, operation).assert_not_called()
                self.page.country.select_option.assert_not_called()
                self.page.skill.select_option.assert_not_called()
                self.page.dependency_status.return_value = {
                    "countries": [self.data.country],
                    "skills": [self.data.skill],
                    "years": [self.data.year],
                }

    def test_opcoes_disponiveis_permite_preenchimento_normal(self):
        self.page.fill_complete(self.data, self.photo)

        self.page.fill_identity.assert_called_once_with(self.data)
        self.page.upload_photo.assert_called_once_with(self.photo)
        self.page.country.select_option.assert_called_once_with(
            label=self.data.country
        )
        self.page.skill.select_option.assert_called_once_with(
            label=self.data.skill
        )


class TestRegistrationOptionIdentifiers(unittest.TestCase):
    def test_precheck_usa_rotulos_para_pais_e_habilidade_e_valor_para_ano(self):
        page = object.__new__(RegisterPage)
        choices = (
            ("country", "IN", "India"),
            ("skill", "python3", "Python"),
            ("year", "1995", "Ano de 1995"),
        )
        for attribute, value, label in choices:
            select = Mock()
            select.locator.return_value.evaluate_all.return_value = [
                {"value": "", "label": "Selecione"},
                {"value": value, "label": label},
            ]
            setattr(page, attribute, select)

        self.assertEqual(
            page.dependency_status(),
            {"countries": ["India"], "skills": ["Python"], "years": ["1995"]},
        )


class TestLanguagePicker(unittest.TestCase):
    @patch("pages.register_page.expect")
    def test_abre_widget_antes_de_aguardar_opcoes(self, expect):
        page = object.__new__(RegisterPage)
        page.page = Mock()
        page.language_picker = Mock()
        events = Mock()
        events.attach_mock(page.language_picker.click, "open")
        events.attach_mock(expect.return_value.to_be_visible, "wait")
        options = page.page.locator.return_value
        events.attach_mock(options.filter.return_value.click, "select")

        page.select_languages(("English", "Portuguese"))

        self.assertEqual(events.mock_calls, [
            call.open(), call.wait(timeout=10000), call.select(),
            call.wait(timeout=10000), call.select(),
        ])

    @patch("pages.register_page.expect")
    def test_idioma_ausente_falha_sem_simular_selecao(self, expect):
        page = object.__new__(RegisterPage)
        page.page = Mock()
        page.language_picker = Mock()
        expect.return_value.to_be_visible.side_effect = AssertionError("ausente")

        with self.assertRaisesRegex(SiteDependencyError, "Portuguese"):
            page.select_languages(("Portuguese",))

        page.page.locator.return_value.filter.return_value.click.assert_not_called()


if __name__ == "__main__":
    unittest.main()
