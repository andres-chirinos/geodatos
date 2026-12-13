---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - ATE's (ex concesiones mineras)_ Bolivia"
description: "El mapa muestra las Autorizaciones Transitorias Especiales ATE's (ex concesiones mineras) de tres tipos: Cooperativa (C), Empresa (E) y Particular (P) en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, información recopilada del Servicio Técnico de Minas (SETMIN) del 2014. Da…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/metadata.json"
    title: "Metadatos de geonode:ckylmt_exconcesiones_mineras en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - ATE's (ex concesiones mineras)_ Bolivia"
    alt_label:
      - "geonode:ckylmt_exconcesiones_mineras"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35302
      sha256: "181983a6bf5bcb96b2db6bee502b9ce946de8ab764290f982c6f11da30a2c31a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 103694
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43734
      sha256: "465bdfdb35fdad4330487acf0c30e24d03579bf186215188b64d8d32fc2df29d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.990624, -17.048078, -68.061208, -16.067192]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - ATE's (ex concesiones mineras)_ Bolivia

El mapa muestra las Autorizaciones Transitorias Especiales ATE's (ex concesiones mineras) de tres tipos: Cooperativa (C), Empresa (E) y Particular (P) en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, información recopilada del Servicio Técnico de Minas (SETMIN) del 2014. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_exconcesiones_mineras`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 143
- **Extensión WGS84:** `[-68.990624, -17.048078, -68.061208, -16.067192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_exconcesiones_mineras`).
[^metadata]: Metadatos de geonode:ckylmt_exconcesiones_mineras en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_exconcesiones_mineras/datapackage.json`).
