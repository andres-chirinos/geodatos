---
type: "Dataset"
title: "Cobertura de Servicios Financieros por Municipio agosto 2019, Bolivia"
description: "Muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta agosto del 2019, se tiene un total de 220 municipios con cobertura financiera, el 16% es \"Alta Cobertura\" con 55 municipios, el 22% es \"Media Cobertura\" con 74 municipios, el 27% es \"Baja Cobertura\" con 91 m…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/asfi.Servicios_Financieros_ASFI31082019"
    title: "Ítem archivado en Archive.org (asfi.Servicios_Financieros_ASFI31082019)"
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
      es: "Cobertura de Servicios Financieros por Municipio agosto 2019, Bolivia"
    alt_label:
      - "asfi:Servicios_Financieros_ASFI31082019"
      - "asfi.Servicios_Financieros_ASFI31082019"
  distributions:
    - ref: "https://archive.org/download/asfi.Servicios_Financieros_ASFI31082019/asfi:Servicios_Financieros_ASFI31082019.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20329164
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cobertura de Servicios Financieros por Municipio agosto 2019, Bolivia

Muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta agosto del 2019, se tiene un total de 220 municipios con cobertura financiera, el 16% es "Alta Cobertura" con 55 municipios, el 22% es "Media Cobertura" con 74 municipios, el 27% es "Baja Cobertura" con 91 municipios y el 35% es "Nula Cobertura" con 119 municipios. El 93% de la población boliviana cuenta con cobertura de servicios financieros,  existen 6.921 Puntos de Atención Financiera (PAF). Información obtenida de la Autoridad de Supervisión del Sistema Financiero (ASFI) al 16 de septiembre del 2019.

## Ficha técnica

- **Capa original:** `asfi:Servicios_Financieros_ASFI31082019`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`asfi.Servicios_Financieros_ASFI31082019`](https://archive.org/details/asfi.Servicios_Financieros_ASFI31082019)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (asfi.Servicios_Financieros_ASFI31082019) (`https://archive.org/details/asfi.Servicios_Financieros_ASFI31082019`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
