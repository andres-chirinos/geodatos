---
type: "Dataset"
title: "Mapa de Consultorios Vecinales Municipio El Alto 2015"
description: "Localiza los consultorios vecinales que se hallan en el Municipio de El Alto donde hay una atención médica integral gratuita a toda la población, los servicios son: seguro de salud (SUMI, SESO, SSPAM), partos domiciliarios, vacunación gratuita, examen de papanicolao y otros. Información obtenida de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_consultorio_vecinal"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_consultorio_vecinal)"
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
      es: "Mapa de Consultorios Vecinales Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_consultorio_vecinal"
      - "geobolivia_GobMunicipal.elalto_consultorio_vecinal"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_consultorio_vecinal/GobMunicipal:elalto_consultorio_vecinal.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93996
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Consultorios Vecinales Municipio El Alto 2015

Localiza los consultorios vecinales que se hallan en el Municipio de El Alto donde hay una atención médica integral gratuita a toda la población, los servicios son: seguro de salud (SUMI, SESO, SSPAM), partos domiciliarios, vacunación gratuita, examen de papanicolao y otros. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_consultorio_vecinal`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_consultorio_vecinal`](https://archive.org/details/geobolivia_GobMunicipal.elalto_consultorio_vecinal)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_consultorio_vecinal) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_consultorio_vecinal`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
