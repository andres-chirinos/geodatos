---
type: "Dataset"
title: "Mapa Paso de Frontera Sudamérica COSIPLAN_ 2015"
description: "Puntos que representan la ubicación geográfica de lugares para la entrada y salida de un país oficialmente reconocidos por éste. Puede ser marítimo, fluvial, terrestre y aeroportuario. contiene información acerda de: nombre, tipo de paso, control fronterizo asociado entre otras."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/metadata.json"
    title: "Metadatos de geonode:paso_frontera en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Paso de Frontera Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:paso_frontera"
      - "geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50577
      sha256: "9d5a59140c517a86aac1da360c6795527b7d42b10801354901c4ec63bad0856f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 303795
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51601
      sha256: "8a240475791d9d2efb0dd5ad453fffbf672e03c6c18cacd6de253026db4ba1d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.678889, -54.833333, -34.82725, 11.850427]
---

# Mapa Paso de Frontera Sudamérica COSIPLAN_ 2015

Puntos que representan la ubicación geográfica de lugares para la entrada y salida de un país oficialmente reconocidos por éste. Puede ser marítimo, fluvial, terrestre y aeroportuario. contiene información acerda de: nombre, tipo de paso, control fronterizo asociado entre otras.

## Ficha técnica

- **Capa original:** `geonode:paso_frontera`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 719
- **Extensión WGS84:** `[-80.678889, -54.833333, -34.82725, 11.850427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_paso_frontera`).
[^metadata]: Metadatos de geonode:paso_frontera en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_paso_frontera/datapackage.json`).
