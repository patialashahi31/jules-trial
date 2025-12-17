import unittest
from unittest.mock import patch, MagicMock
from bs4 import BeautifulSoup
import apps.scraper.main as main_module

class TestScraper(unittest.TestCase):
    @patch('apps.scraper.main.requests.get')
    def test_scrape_example_parsing(self, mock_get):
        # Mock the response content with the problematic HTML structure
        mock_response = MagicMock()
        mock_response.text = '<html><head><title>Test Page</title></head><body><p>First Paragraph.<p><a>Second Paragraph</a></body></html>'
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        # We capture stdout to verify the output
        with patch('builtins.print') as mock_print:
            main_module.scrape_example()

            # Verify calls
            # print calls: Title, P1, P2
            # Expected P1: "First Paragraph."
            # Expected P2: "Second Paragraph"

            # Extract arguments from print calls
            print_args = [call.args[0] for call in mock_print.call_args_list]

            # Check for Paragraph 1
            p1_output = next((arg for arg in print_args if arg.startswith("Paragraph 1:")), None)
            self.assertIsNotNone(p1_output)
            self.assertIn("First Paragraph.", p1_output)
            self.assertNotIn("Second Paragraph", p1_output, "Paragraph 1 should not contain content of Paragraph 2")

            # Check for Paragraph 2
            p2_output = next((arg for arg in print_args if arg.startswith("Paragraph 2:")), None)
            self.assertIsNotNone(p2_output)
            self.assertIn("Second Paragraph", p2_output)

if __name__ == '__main__':
    unittest.main()
