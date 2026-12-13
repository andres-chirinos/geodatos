---
type: "Dataset"
title: "Esquema regulador del departamento de Tarija. (2005)"
description: "Información geoespacial del esquema regulador del departamento de Tarija, que contempla la delimitación de las manchas urbanas consolidadas, áreas de expansión y áreas de equipamiento, así como también ríos, quebradas y vías de comunicación, a escala 1:500000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/metadata.json"
    title: "Metadatos de geonode:urbano_e56e4edd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Esquema regulador del departamento de Tarija. (2005)"
    alt_label:
      - "geonode:urbano_e56e4edd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5209
      sha256: "0ebcc52148989421c7ade4fc1eec1db308eec38f0cfbd9948721d7aa81789780"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6487
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20038
      sha256: "438b214d44a22a7aa37d2e8572b44d16dc170d3d7645c1e170962a59ff1d0dda"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.747291, -22.748012, -63.44736, -21.255179]
---

# Esquema regulador del departamento de Tarija. (2005)

Información geoespacial del esquema regulador del departamento de Tarija, que contempla la delimitación de las manchas urbanas consolidadas, áreas de expansión y áreas de equipamiento, así como también ríos, quebradas y vías de comunicación, a escala 1:500000.

## Ficha técnica

- **Capa original:** `geonode:urbano_e56e4edd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-64.747291, -22.748012, -63.44736, -21.255179]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_urbano_e56e4edd`).
[^metadata]: Metadatos de geonode:urbano_e56e4edd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_urbano_e56e4edd/datapackage.json`).
