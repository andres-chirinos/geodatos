---
type: "Dataset"
title: "Mapa Instituciones Públicas del Municipio de El Alto 2015"
description: "Muestra la ubicación y características de las Instituciones Publicas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 20…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_inst_publicas"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_inst_publicas)"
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
      es: "Mapa Instituciones Públicas del Municipio de El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_inst_publicas"
      - "geobolivia_GobMunicipal.elalto_inst_publicas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_inst_publicas/GobMunicipal:elalto_inst_publicas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35498
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Instituciones Públicas del Municipio de El Alto 2015

Muestra la ubicación y características de las Instituciones Publicas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_inst_publicas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_inst_publicas`](https://archive.org/details/geobolivia_GobMunicipal.elalto_inst_publicas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_inst_publicas) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_inst_publicas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
