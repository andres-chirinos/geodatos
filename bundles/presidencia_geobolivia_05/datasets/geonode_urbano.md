---
type: "Dataset"
title: "Mapa del esquema regulador del departamento de Tarija_ 2005"
description: "Este mapa presenta el esquema regulador del departamento de Tarija, que contempla la delimitación de las manchas urbanas consolidadas, áreas de expansión y áreas de equipamiento, así como también ríos, quebradas y vías de comunicación, a escala 1:500000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_urbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/metadata.json"
    title: "Metadatos de geonode:urbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del esquema regulador del departamento de Tarija_ 2005"
    alt_label:
      - "geonode:urbano"
      - "geodatosbolivia_presidencia_geobolivia_geonode_urbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5487
      sha256: "50d4287c743243d079126d4073baac1fdcf1ba5dfcb9410dd387e9e7bdc610d3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6409
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20038
      sha256: "438b214d44a22a7aa37d2e8572b44d16dc170d3d7645c1e170962a59ff1d0dda"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.747291, -22.748012, -63.44736, -21.255179]
---

# Mapa del esquema regulador del departamento de Tarija_ 2005

Este mapa presenta el esquema regulador del departamento de Tarija, que contempla la delimitación de las manchas urbanas consolidadas, áreas de expansión y áreas de equipamiento, así como también ríos, quebradas y vías de comunicación, a escala 1:500000.

## Ficha técnica

- **Capa original:** `geonode:urbano`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_urbano`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-64.747291, -22.748012, -63.44736, -21.255179]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_urbano) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano`).
[^metadata]: Metadatos de geonode:urbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano/datapackage.json`).
