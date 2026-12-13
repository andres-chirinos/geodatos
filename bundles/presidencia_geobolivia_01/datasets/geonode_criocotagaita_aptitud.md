---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Aptitud de Uso de la Tierra_ Bolivia"
description: "Muestra la información relevante de Aptitud de Uso de la Tierra en la cuenca del Río Cotagaita como ser: Uso agrícola extensivo, Uso ganadero extensivo, Uso agropecuario extensivo, Protección con uso ganadero extensivo limitado, Protección con uso ganadero extensivo limitado, Protección con uso agr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/metadata.json"
    title: "Metadatos de geonode:criocotagaita_aptitud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Aptitud de Uso de la Tierra_ Bolivia"
    alt_label:
      - "geonode:criocotagaita_aptitud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 378361
      sha256: "7a2f61a503fad796fbb98d31587b192f02f3e23c5d97e889dbff8276d88d4cab"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 825796
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 164802
      sha256: "4f6c11d715cdd734b31bfcf1aa2f9caf5337d163aeef5cd12fba9b4a8028386a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370477, -21.375014, -65.415501, -20.294419]
---

# Plan Director Cuenca Río Cotagaita - Aptitud de Uso de la Tierra_ Bolivia

Muestra la información relevante de Aptitud de Uso de la Tierra en la cuenca del Río Cotagaita como ser: Uso agrícola extensivo, Uso ganadero extensivo, Uso agropecuario extensivo, Protección con uso ganadero extensivo limitado, Protección con uso ganadero extensivo limitado, Protección con uso agropecuario extensivo limitado, Protección. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_aptitud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-66.370477, -21.375014, -65.415501, -20.294419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_aptitud`).
[^metadata]: Metadatos de geonode:criocotagaita_aptitud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_aptitud/datapackage.json`).
