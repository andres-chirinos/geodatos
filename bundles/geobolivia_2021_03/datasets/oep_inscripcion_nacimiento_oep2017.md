---
type: "Dataset"
title: "Inscripción de Nacimientos de Personas Mayores de 12 años a Octubre 2017, Bolivia"
description: "Muestra la cantidad de registros de nacimiento a nivel departamental de personas mayores de 12 años, trabajo realizado por el Servicio de Registro Cívico (SERECI). El total Adolescentes de 12 a 18 años es 220 registros, total mayores de 18 a 60 años es 3.099, total mayores de 60 y más años es 950,…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/oep.Inscripcion_Nacimiento_Oep2017"
    title: "Ítem archivado en Archive.org (oep.Inscripcion_Nacimiento_Oep2017)"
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
      es: "Inscripción de Nacimientos de Personas Mayores de 12 años a Octubre 2017, Bolivia"
    alt_label:
      - "oep:Inscripcion_Nacimiento_Oep2017"
      - "oep.Inscripcion_Nacimiento_Oep2017"
  distributions:
    - ref: "https://archive.org/download/oep.Inscripcion_Nacimiento_Oep2017/oep:Inscripcion_Nacimiento_Oep2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4566539
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Inscripción de Nacimientos de Personas Mayores de 12 años a Octubre 2017, Bolivia

Muestra la cantidad de registros de nacimiento a nivel departamental de personas mayores de 12 años, trabajo realizado por el Servicio de Registro Cívico (SERECI). El total Adolescentes de 12 a 18 años es 220 registros, total mayores de 18 a 60 años es 3.099, total mayores de 60 y más años es 950, el total departamental es 4.269 registros. Información obtenida del Órgano Electoral Plurinacional en base a reportes de las Direcciones Departamentales, con datos a octubre de 2017.

## Ficha técnica

- **Capa original:** `oep:Inscripcion_Nacimiento_Oep2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`oep.Inscripcion_Nacimiento_Oep2017`](https://archive.org/details/oep.Inscripcion_Nacimiento_Oep2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (oep.Inscripcion_Nacimiento_Oep2017) (`https://archive.org/details/oep.Inscripcion_Nacimiento_Oep2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
