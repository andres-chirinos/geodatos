---
type: "Dataset"
title: "Mapa Lagunas del Municipio El Alto 2015"
description: "Localiza los lagos y lagunas del Municipio de El Alto, a escala 1: 15000, obtenida del Servicio Nacional de Hidrografía Naval año 2012. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_lagunas"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_lagunas)"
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
      es: "Mapa Lagunas del Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_lagunas"
      - "geobolivia_GobMunicipal.elalto_lagunas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_lagunas/GobMunicipal:elalto_lagunas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23501
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Lagunas del Municipio El Alto 2015

Localiza los lagos y lagunas del Municipio de El Alto, a escala 1: 15000, obtenida del Servicio Nacional de Hidrografía Naval año 2012. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_lagunas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_lagunas`](https://archive.org/details/geobolivia_GobMunicipal.elalto_lagunas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_lagunas) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_lagunas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
