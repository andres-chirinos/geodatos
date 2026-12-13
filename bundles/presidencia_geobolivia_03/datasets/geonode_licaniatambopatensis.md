---
type: "Dataset"
title: "licaniatambopatensis"
description: "Capa vectorial geonode:licaniatambopatensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/metadata.json"
    title: "Metadatos de geonode:licaniatambopatensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "licaniatambopatensis"
    alt_label:
      - "geonode:licaniatambopatensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11413
      sha256: "5e056eabbe5353f4141a744710f8ea03cb756ec431f008dc7f5a5dfa36898885"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 208990
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26108
      sha256: "9bceac818b62fc3c2d52a9e61865ee98d02e8abbeaf976074ea116b729677ab3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.949994, -14.466664, -60.424994, -3.399997]
---

# licaniatambopatensis

Capa vectorial geonode:licaniatambopatensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:licaniatambopatensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-73.949994, -14.466664, -60.424994, -3.399997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_licaniatambopatensis`).
[^metadata]: Metadatos de geonode:licaniatambopatensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniatambopatensis/datapackage.json`).
