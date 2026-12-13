---
type: "Dataset"
title: "Mapa Zona Edificada Sudamérica COSIPLAN (Polígonos)_ 2015"
description: "Polígonos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/metadata.json"
    title: "Metadatos de geonode:zona_edificada_poligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Zona Edificada Sudamérica COSIPLAN (Polígonos)_ 2015"
    alt_label:
      - "geonode:zona_edificada_poligono"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8241145
      sha256: "60cf07012e88495439c9f0403678c781da287c865bd28c06c3a22cbf843625f1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19629999
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 579763
      sha256: "c54e6e2cb2d34fdaa51d028a4c04d088e55aa37d2f8015a5f4cd7c988805c339"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.971114, -54.832924, -34.845901, 11.951688]
---

# Mapa Zona Edificada Sudamérica COSIPLAN (Polígonos)_ 2015

Polígonos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones.

## Ficha técnica

- **Capa original:** `geonode:zona_edificada_poligono`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6425
- **Extensión WGS84:** `[-90.971114, -54.832924, -34.845901, 11.951688]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_poligono`).
[^metadata]: Metadatos de geonode:zona_edificada_poligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_poligono/datapackage.json`).
