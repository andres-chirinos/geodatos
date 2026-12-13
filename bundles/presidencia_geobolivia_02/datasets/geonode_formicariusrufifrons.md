---
type: "Dataset"
title: "formicariusrufifrons"
description: "Capa vectorial geonode:formicariusrufifrons de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/metadata.json"
    title: "Metadatos de geonode:formicariusrufifrons en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "formicariusrufifrons"
    alt_label:
      - "geonode:formicariusrufifrons"
      - "geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 115534
      sha256: "4e399cca2c546f2e90239ff69d0a3341c9bc4f56b2feacd9d54e4931f81c3ae9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3104740
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 157550
      sha256: "9c10cc7f1434c3a85b793915618b928b96b1f57d71b8fed46681d821dc2bb0f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.749994, -14.074998, -68.566661, -9.408331]
---

# formicariusrufifrons

Capa vectorial geonode:formicariusrufifrons de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:formicariusrufifrons`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4868
- **Extensión WGS84:** `[-73.749994, -14.074998, -68.566661, -9.408331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_formicariusrufifrons`).
[^metadata]: Metadatos de geonode:formicariusrufifrons en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_formicariusrufifrons/datapackage.json`).
