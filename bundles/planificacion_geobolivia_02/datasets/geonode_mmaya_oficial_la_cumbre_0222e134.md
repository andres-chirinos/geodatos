---
type: "Dataset"
title: "La Cumbre - GAM La Paz"
description: "Información geográfica de La Cumbre, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/metadata.json"
    title: "Metadatos de geonode:mmaya_oficial_la_cumbre_0222e134 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "La Cumbre - GAM La Paz"
    alt_label:
      - "geonode:mmaya_oficial_la_cumbre_0222e134"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6589
      sha256: "af8f1386f408bf5090af9647de8546c7252cfc7c7cdeabc239e0142a38062306"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6597
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18869
      sha256: "a6f2e8b40f70cfee94b50cd8d713db8ff4e8e0717255630d7bb3c75b137f576b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.089347, -16.448796, -68.070148, -16.428427]
---

# La Cumbre - GAM La Paz

Información geográfica de La Cumbre, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_oficial_la_cumbre_0222e134`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.089347, -16.448796, -68.070148, -16.428427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_oficial_la_cumbre_0222e134`).
[^metadata]: Metadatos de geonode:mmaya_oficial_la_cumbre_0222e134 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_oficial_la_cumbre_0222e134/datapackage.json`).
