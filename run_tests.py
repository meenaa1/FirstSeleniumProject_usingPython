import unittest
import HtmlTestRunner

suite = unittest.TestLoader().discover("POMProject.Tests")

runner = HtmlTestRunner.HTMLTestRunner(
    output="Reports",
    report_name="Login_Report",
    combine_reports=True,
    add_timestamp=True
)

runner.run(suite)