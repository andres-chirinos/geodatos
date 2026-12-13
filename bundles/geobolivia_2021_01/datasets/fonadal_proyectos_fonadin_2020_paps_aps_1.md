---
type: "Dataset"
title: "Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II, APS-SA, Bolivia"
description: "capa de información geográfica muestra los proyectos cofinanciados por el FONADIN a través de los convenios de financiamiento PAPS II y APS-SA. Información referencial de proyectos productivos y con precisión submetrica en caso de proyectos de infraestructura. En el caso de proyectos productivos mu…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1"
    title: "Ítem archivado en Archive.org (geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1)"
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
      es: "Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II, APS-SA, Bolivia"
    alt_label:
      - "fonadal:Proyectos_Fonadin_2020_Paps_Aps_1"
      - "geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1/fonadal:Proyectos_Fonadin_2020_Paps_Aps_1.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 801985
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II, APS-SA, Bolivia

capa de información geográfica muestra los proyectos cofinanciados por el FONADIN a través de los convenios de financiamiento PAPS II y APS-SA. Información referencial de proyectos productivos y con precisión submetrica en caso de proyectos de infraestructura. En el caso de proyectos productivos muestra la localización de la comunidades beneficiadas y en el caso de proyectos de infraestructura se levanto las coordenadas a través de sistemas de posicionamiento global (GPS). Información obtenida del FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `fonadal:Proyectos_Fonadin_2020_Paps_Aps_1`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1`](https://archive.org/details/geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1) (`https://archive.org/details/geobolivia_fonadal.Proyectos_Fonadin_2020_Paps_Aps_1`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
