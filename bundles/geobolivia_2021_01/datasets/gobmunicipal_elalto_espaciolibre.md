---
type: "Dataset"
title: "Espacios libres del Municipio El Alto 2015"
description: "Muestra la ubicación y característica de los espacios libres del Municipio del El Alto a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.elalto_espaciolibre"
    title: "Ítem archivado en Archive.org (GobMunicipal.elalto_espaciolibre)"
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
      es: "Espacios libres del Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_espaciolibre"
      - "GobMunicipal.elalto_espaciolibre"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.elalto_espaciolibre/GobMunicipal:elalto_espaciolibre.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27087
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Espacios libres del Municipio El Alto 2015

Muestra la ubicación y característica de los espacios libres del Municipio del El Alto a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_espaciolibre`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.elalto_espaciolibre`](https://archive.org/details/GobMunicipal.elalto_espaciolibre)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.elalto_espaciolibre) (`https://archive.org/details/GobMunicipal.elalto_espaciolibre`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
