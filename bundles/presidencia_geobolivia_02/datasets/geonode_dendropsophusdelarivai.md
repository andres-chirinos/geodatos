---
type: "Dataset"
title: "dendropsophusdelarivai"
description: "Capa vectorial geonode:dendropsophusdelarivai de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/metadata.json"
    title: "Metadatos de geonode:dendropsophusdelarivai en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "dendropsophusdelarivai"
    alt_label:
      - "geonode:dendropsophusdelarivai"
      - "geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 82899
      sha256: "4c223537c2914ea35a0562e4d135788d57865862db6dc5e65998f2c257df75ae"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1847332
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100301
      sha256: "e9adad892dfd8898e664c6ff31e640bd411a762ee580cde3a234542907f1250a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.224994, -17.649998, -63.816661, -11.349997]
---

# dendropsophusdelarivai

Capa vectorial geonode:dendropsophusdelarivai de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:dendropsophusdelarivai`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2868
- **Extensión WGS84:** `[-71.224994, -17.649998, -63.816661, -11.349997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusdelarivai`).
[^metadata]: Metadatos de geonode:dendropsophusdelarivai en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusdelarivai/datapackage.json`).
