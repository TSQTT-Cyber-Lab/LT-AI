<!-- source: S317 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/Ket_qua_kiem_chung.json -->
# [S317] Ket_qua_kiem_chung.json

[
  {
    "code": "AI01",
    "status": "PASS",
    "clean_rows": 180,
    "metrics": {
      "precision": 0.8387096774193549,
      "recall": 0.8387096774193549,
      "f1": 0.8387096774193549,
      "confusion_matrix": [
        [
          24,
          5
        ],
        [
          5,
          26
        ]
      ]
    },
    "api_cases": {
      "ok": {
        "ok": true,
        "summary": "AI01: received 4 metrics. Verify conclusions with the computed results."
      },
      "rate_limit": {
        "ok": false,
        "error": "rate_limit",
        "status": 429
      },
      "invalid_json": {
        "ok": false,
        "error": "invalid_json"
      },
      "bad_schema": {
        "ok": false,
        "error": "invalid_schema"
      },
      "timeout": {
        "ok": false,
        "error": "timeout"
      },
      "missing_key": {
        "ok": false,
        "error": "missing_key"
      }
    },
    "extra_checks": [
      "tag input edge cases",
      "OSError",
      "HTTP 401",
      "no missing features",
      "unique IDs",
      "train/test disjoint where applicable",
      "Git bundle verified"
    ],
    "summary": [
      {
        "region": "A",
        "n": 90,
        "mean_x1": 49.96666666666667
      },
      {
        "region": "B",
        "n": 90,
        "mean_x1": 58.05555555555556
      }
    ]
  },
  {
    "code": "AI02",
    "status": "PASS",
    "clean_rows": 180,
    "metrics": {
      "precision": 0.75,
      "recall": 0.8571428571428571,
      "f1": 0.8,
      "confusion_matrix": [
        [
          24,
          8
        ],
        [
          4,
          24
        ]
      ]
    },
    "api_cases": {
      "ok": {
        "ok": true,
        "summary": "AI02: received 4 metrics. Verify conclusions with the computed results."
      },
      "rate_limit": {
        "ok": false,
        "error": "rate_limit",
        "status": 429
      },
      "invalid_json": {
        "ok": false,
        "error": "invalid_json"
      },
      "bad_schema": {
        "ok": false,
        "error": "invalid_schema"
      },
      "timeout": {
        "ok": false,
        "error": "timeout"
      },
      "missing_key": {
        "ok": false,
        "error": "missing_key"
      }
    },
    "extra_checks": [
      "tag input edge cases",
      "OSError",
      "HTTP 401",
      "no missing features",
      "unique IDs",
      "train/test disjoint where applicable",
      "Git bundle verified"
    ],
    "summary": [
      {
        "region": "A",
        "n": 87,
        "mean_x1": 53.39080459770115
      },
      {
        "region": "B",
        "n": 93,
        "mean_x1": 47.516129032258064
      }
    ]
  },
  {
    "code": "AI03",
    "status": "PASS",
    "clean_rows": 180,
    "metrics": {
      "mae": 2.823333540802078,
      "rmse": 3.5712594788998193
    },
    "api_cases": {
      "ok": {
        "ok": true,
        "summary": "AI03: received 2 metrics. Verify conclusions with the computed results."
      },
      "rate_limit": {
        "ok": false,
        "error": "rate_limit",
        "status": 429
      },
      "invalid_json": {
        "ok": false,
        "error": "invalid_json"
      },
      "bad_schema": {
        "ok": false,
        "error": "invalid_schema"
      },
      "timeout": {
        "ok": false,
        "error": "timeout"
      },
      "missing_key": {
        "ok": false,
        "error": "missing_key"
      }
    },
    "extra_checks": [
      "tag input edge cases",
      "OSError",
      "HTTP 401",
      "no missing features",
      "unique IDs",
      "train/test disjoint where applicable",
      "Git bundle verified"
    ],
    "summary": [
      {
        "region": "A",
        "n": 83,
        "mean_x1": 51.933734939759034
      },
      {
        "region": "B",
        "n": 97,
        "mean_x1": 51.08762886597938
      }
    ]
  },
  {
    "code": "AI04",
    "status": "PASS",
    "clean_rows": 180,
    "metrics": {
      "mae": 3.158088880382224,
      "rmse": 5.665997834282908
    },
    "api_cases": {
      "ok": {
        "ok": true,
        "summary": "AI04: received 2 metrics. Verify conclusions with the computed results."
      },
      "rate_limit": {
        "ok": false,
        "error": "rate_limit",
        "status": 429
      },
      "invalid_json": {
        "ok": false,
        "error": "invalid_json"
      },
      "bad_schema": {
        "ok": false,
        "error": "invalid_schema"
      },
      "timeout": {
        "ok": false,
        "error": "timeout"
      },
      "missing_key": {
        "ok": false,
        "error": "missing_key"
      }
    },
    "extra_checks": [
      "tag input edge cases",
      "OSError",
      "HTTP 401",
      "no missing features",
      "unique IDs",
      "train/test disjoint where applicable",
      "Git bundle verified"
    ],
    "summary": [
      {
        "region": "A",
        "n": 82,
        "mean_x1": 53.26829268292683
      },
      {
        "region": "B",
        "n": 98,
        "mean_x1": 51.1530612244898
      }
    ]
  },
  {
    "code": "AI05",
    "status": "PASS",
    "clean_rows": 240,
    "metrics": {
      "inertia_k2": 227.20968329503813,
      "inertia_k3": 27.43170675470123
    },
    "api_cases": {
      "ok": {
        "ok": true,
        "summary": "AI05: received 2 metrics. Verify conclusions with the computed results."
      },
      "rate_limit": {
        "ok": false,
        "error": "rate_limit",
        "status": 429
      },
      "invalid_json": {
        "ok": false,
        "error": "invalid_json"
      },
      "bad_schema": {
        "ok": false,
        "error": "invalid_schema"
      },
      "timeout": {
        "ok": false,
        "error": "timeout"
      },
      "missing_key": {
        "ok": false,
        "error": "missing_key"
      }
    },
    "extra_checks": [
      "tag input edge cases",
      "OSError",
      "HTTP 401",
      "no missing features",
      "unique IDs",
      "train/test disjoint where applicable",
      "Git bundle verified"
    ],
    "summary": [
      {
        "region": "A",
        "n": 126,
        "mean_x1": 45.817460317460316
      },
      {
        "region": "B",
        "n": 114,
        "mean_x1": 46.8421052631579
      }
    ]
  },
  {
    "code": "AI06",
    "status": "PASS",
    "clean_rows": 240,
    "metrics": {
      "inertia_k2": 229.9389871084265,
      "inertia_k3": 26.46632541632576
    },
    "api_cases": {
      "ok": {
        "ok": true,
        "summary": "AI06: received 2 metrics. Verify conclusions with the computed results."
      },
      "rate_limit": {
        "ok": false,
        "error": "rate_limit",
        "status": 429
      },
      "invalid_json": {
        "ok": false,
        "error": "invalid_json"
      },
      "bad_schema": {
        "ok": false,
        "error": "invalid_schema"
      },
      "timeout": {
        "ok": false,
        "error": "timeout"
      },
      "missing_key": {
        "ok": false,
        "error": "missing_key"
      }
    },
    "extra_checks": [
      "tag input edge cases",
      "OSError",
      "HTTP 401",
      "no missing features",
      "unique IDs",
      "train/test disjoint where applicable",
      "Git bundle verified"
    ],
    "summary": [
      {
        "region": "A",
        "n": 138,
        "mean_x1": 48.69565217391305
      },
      {
        "region": "B",
        "n": 102,
        "mean_x1": 42.794117647058826
      }
    ]
  }
]