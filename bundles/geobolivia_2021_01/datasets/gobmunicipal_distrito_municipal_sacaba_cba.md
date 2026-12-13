---
type: "Dataset"
title: "Distritos Municipales de Sacaba Departamento de Cochabamba"
description: "Muestra los limites referenciales de los distritos municipales de Sacaba del departamento de Cochabamba."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.distrito_municipal_Sacaba_CBA"
    title: "Ítem archivado en Archive.org (GobMunicipal.distrito_municipal_Sacaba_CBA)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipales de Sacaba Departamento de Cochabamba"
    alt_label:
      - "GobMunicipal:distrito_municipal_Sacaba_CBA"
      - "GobMunicipal.distrito_municipal_Sacaba_CBA"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.distrito_municipal_Sacaba_CBA/GobMunicipal:distrito_municipal_Sacaba_CBA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106435
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Distritos Municipales de Sacaba Departamento de Cochabamba

Muestra los limites referenciales de los distritos municipales de Sacaba del departamento de Cochabamba.

## Ficha técnica

- **Capa original:** `GobMunicipal:distrito_municipal_Sacaba_CBA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.distrito_municipal_Sacaba_CBA`](https://archive.org/details/GobMunicipal.distrito_municipal_Sacaba_CBA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.distrito_municipal_Sacaba_CBA) (`https://archive.org/details/GobMunicipal.distrito_municipal_Sacaba_CBA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
