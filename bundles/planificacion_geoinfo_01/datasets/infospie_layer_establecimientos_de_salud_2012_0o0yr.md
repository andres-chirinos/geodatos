---
type: "Dataset"
title: "Establecimientos de salud (2012)"
description: "El mapa presenta la distribución de las diferentes categorías de establecimientos de salud en todo el Estado Plirinacional de Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/metadata.json"
    title: "Metadatos de infospie:layer_establecimientos_de_salud_2012_0o0yr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de salud (2012)"
    alt_label:
      - "infospie:layer_establecimientos_de_salud_2012_0o0yr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 111308
      sha256: "b2c40613def8bfacacac2104df733aa51293b8cbfd92b8f148b03812ed3b7693"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 834400
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83196
      sha256: "66f733730a35723174376d235ff767fe78474f57d380285b5d53e00c6af52dbd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567, -22.845, -57.710361, -10.014602]
---

# Establecimientos de salud (2012)

El mapa presenta la distribución de las diferentes categorías de establecimientos de salud en todo el Estado Plirinacional de Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_establecimientos_de_salud_2012_0o0yr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2810
- **Extensión WGS84:** `[-69.567, -22.845, -57.710361, -10.014602]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2012_0o0yr`).
[^metadata]: Metadatos de infospie:layer_establecimientos_de_salud_2012_0o0yr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2012_0o0yr/datapackage.json`).
