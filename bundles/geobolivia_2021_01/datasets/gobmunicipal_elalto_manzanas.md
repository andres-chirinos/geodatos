---
type: "Dataset"
title: "Mapa Manzanas del Municipio El Alto 2015"
description: "Muestra la ubicación y caracteristicas de las manzanas del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a través de Dirección de Adminstración Territorial y Catastro 2013 y procesada por la Dirección de Ordenamiento Teritorial y Planific…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_manzanas"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_manzanas)"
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
      es: "Mapa Manzanas del Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_manzanas"
      - "geobolivia_GobMunicipal.elalto_manzanas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_manzanas/GobMunicipal:elalto_manzanas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24050073
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Manzanas del Municipio El Alto 2015

Muestra la ubicación y caracteristicas de las manzanas del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a través de Dirección de Adminstración Territorial y Catastro 2013 y procesada por la Dirección de Ordenamiento Teritorial y Planificación Estratégica del GAMEA. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_manzanas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_manzanas`](https://archive.org/details/geobolivia_GobMunicipal.elalto_manzanas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_manzanas) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_manzanas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
