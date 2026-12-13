---
type: "Dataset"
title: "Mapa Control Fronterizo Sudamérica COSIPLAN_ 2015"
description: "Puntos que representan la ubicación geográfica de instalaciones establecidas y reconocidas oficialmente como puestos de control de gobierno donde se regula la entrada y salida de personas y bienes de un país. Entre otra información contiene: nombre, habilitación, tipo de tráfico permitido, paso de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/metadata.json"
    title: "Metadatos de geonode:control_fronterizo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Control Fronterizo Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:control_fronterizo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43745
      sha256: "4de199e66a6abfaf4c97bd92bdf2eb7118f6977ee557ebac230ee69e456d9dee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267022
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47820
      sha256: "8f656b4d49477154f7103f1ae4336c77db8276b514670bbcaea04b1e3dcc9a21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.398023, -54.833333, -34.82725, 11.850427]
---

# Mapa Control Fronterizo Sudamérica COSIPLAN_ 2015

Puntos que representan la ubicación geográfica de instalaciones establecidas y reconocidas oficialmente como puestos de control de gobierno donde se regula la entrada y salida de personas y bienes de un país. Entre otra información contiene: nombre, habilitación, tipo de tráfico permitido, paso de frontera asociado.

## Ficha técnica

- **Capa original:** `geonode:control_fronterizo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 643
- **Extensión WGS84:** `[-80.398023, -54.833333, -34.82725, 11.850427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_control_fronterizo`).
[^metadata]: Metadatos de geonode:control_fronterizo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_control_fronterizo/datapackage.json`).
