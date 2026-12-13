---
type: "Dataset"
title: "phrynopusiatamasi"
description: "Capa vectorial geonode:phrynopusiatamasi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/metadata.json"
    title: "Metadatos de geonode:phrynopusiatamasi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phrynopusiatamasi"
    alt_label:
      - "geonode:phrynopusiatamasi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3758
      sha256: "462e524e3268a87da368265976d87f9d0564dc6e6fe6563f66dec00db437f8ea"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21516
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24630
      sha256: "5cd8fb2765a1f507dcf30110c485edf0700f2db381981c273ff35f45db15ba32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.724994, -17.199998, -65.483327, -17.041664]
---

# phrynopusiatamasi

Capa vectorial geonode:phrynopusiatamasi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phrynopusiatamasi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-65.724994, -17.199998, -65.483327, -17.041664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusiatamasi`).
[^metadata]: Metadatos de geonode:phrynopusiatamasi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusiatamasi/datapackage.json`).
