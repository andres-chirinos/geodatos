---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Pasivos Ambientales_ Bolivia"
description: "El mapa muestra la cobertura con información georreferenciada de los pasivos ambientales ubicadas en el área del Plan Director de la Cuenca del Río Grande producto de la actividad minera. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/metadata.json"
    title: "Metadatos de geonode:criogrande_pasivo_ambiental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Pasivos Ambientales_ Bolivia"
    alt_label:
      - "geonode:criogrande_pasivo_ambiental"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8447
      sha256: "bd22fcd40ec821e65ed907931540c07417c641a9d581f7d5d866d07f6b30777b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30839
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23570
      sha256: "dabf3678421c7c1c40c703cf60cf561a0a2e219d11d2606857509940277247d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.784814, -18.681183, -66.375744, -18.075719]
---

# Plan Director de la Cuenca Río Grande - Pasivos Ambientales_ Bolivia

El mapa muestra la cobertura con información georreferenciada de los pasivos ambientales ubicadas en el área del Plan Director de la Cuenca del Río Grande producto de la actividad minera. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_pasivo_ambiental`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-66.784814, -18.681183, -66.375744, -18.075719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_pasivo_ambiental`).
[^metadata]: Metadatos de geonode:criogrande_pasivo_ambiental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_pasivo_ambiental/datapackage.json`).
