---
type: "Dataset"
title: "fuchsiacochabambana"
description: "Capa vectorial geonode:fuchsiacochabambana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/metadata.json"
    title: "Metadatos de geonode:fuchsiacochabambana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fuchsiacochabambana"
    alt_label:
      - "geonode:fuchsiacochabambana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9763
      sha256: "9ef343ed46a349218b6a5a512aee549285900fa1ba54cefdc324d74b3c1a45ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 210866
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33555
      sha256: "2beaf884481e768ba45f33bcb7166adad297e3de10872c5fe0f142c753300e32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.249994, -17.899998, -64.249994, -16.616664]
---

# fuchsiacochabambana

Capa vectorial geonode:fuchsiacochabambana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fuchsiacochabambana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-66.249994, -17.899998, -64.249994, -16.616664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiacochabambana`).
[^metadata]: Metadatos de geonode:fuchsiacochabambana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiacochabambana/datapackage.json`).
