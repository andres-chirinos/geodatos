---
type: "Dataset"
title: "videci_helada"
description: "Capa vectorial geonode:videci_helada de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_videci_helada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_videci_helada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/metadata.json"
    title: "Metadatos de geonode:videci_helada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "videci_helada"
    alt_label:
      - "geonode:videci_helada"
      - "geodatosbolivia_presidencia_geobolivia_geonode_videci_helada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_videci_helada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 246370
      sha256: "ee959c634258f803cc08a224909a009def791804e0b56aa7a658b7175a34a0e3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_videci_helada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 839178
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63722, -22.88463, -57.53139, -9.645199]
---

# videci_helada

Capa vectorial geonode:videci_helada de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:videci_helada`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_videci_helada`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_videci_helada)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 253
- **Extensión WGS84:** `[-69.63722, -22.88463, -57.53139, -9.645199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_videci_helada) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_videci_helada`).
[^metadata]: Metadatos de geonode:videci_helada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_helada/datapackage.json`).
