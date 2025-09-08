function checkLoanApproval(name) {
    let creditScores = {
        "John": 750,
        "Priya": 650
    };
    let creditScore = creditScores[name];
    if (creditScore === undefined) {
        console.log("Applicant not found.");
        return;
    }
    if (creditScore >= 700) {
        console.log("Loan approved for " + name);
    } else {
        console.log("Loan denied for " + name);
    }
}

// Test cases
checkLoanApproval("John");   // Expected: Loan approved for John
checkLoanApproval("Priya");  // Expected: Loan denied for Priya
