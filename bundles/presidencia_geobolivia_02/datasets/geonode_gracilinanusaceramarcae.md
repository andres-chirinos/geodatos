---
type: "Dataset"
title: "gracilinanusaceramarcae"
description: "Capa vectorial geonode:gracilinanusaceramarcae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/metadata.json"
    title: "Metadatos de geonode:gracilinanusaceramarcae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gracilinanusaceramarcae"
    alt_label:
      - "geonode:gracilinanusaceramarcae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 132964
      sha256: "643eded3cb380f8118fd619ca2320fff3bb74868e57c0a79a7fea0f72cae5a13"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2816884
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129698
      sha256: "3af0b7846ed9030e5efdd137c6c3ddedbe6addbb1782ffb87d8ac766f187329f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.433328, -17.791664, -64.449994, -3.266664]
---

# gracilinanusaceramarcae

Capa vectorial geonode:gracilinanusaceramarcae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gracilinanusaceramarcae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4132
- **Extensión WGS84:** `[-79.433328, -17.791664, -64.449994, -3.266664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gracilinanusaceramarcae`).
[^metadata]: Metadatos de geonode:gracilinanusaceramarcae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gracilinanusaceramarcae/datapackage.json`).
