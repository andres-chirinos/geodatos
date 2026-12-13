---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Hidrografía_ Bolivia"
description: "El mapa muestra la georreferenciación de la Red Hídrica del Plan Director de la Cuenca del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/metadata.json"
    title: "Metadatos de geonode:criogrande_hidrografia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Hidrografía_ Bolivia"
    alt_label:
      - "geonode:criogrande_hidrografia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7306524
      sha256: "d44f2f6a21585c35b79944a394404b3f7eb9196267dc81bc9a779710eecd15d8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14409168
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 617684
      sha256: "06bab089c8887c1766e7e73353e9a99b695c86ce6332f50949e92972619c53c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.7515, -20.03118, -62.539692, -15.94003]
---

# Plan Director de la Cuenca Río Grande - Hidrografía_ Bolivia

El mapa muestra la georreferenciación de la Red Hídrica del Plan Director de la Cuenca del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:criogrande_hidrografia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 425
- **Extensión WGS84:** `[-66.7515, -20.03118, -62.539692, -15.94003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_hidrografia`).
[^metadata]: Metadatos de geonode:criogrande_hidrografia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_hidrografia/datapackage.json`).
