---
type: "Dataset"
title: "videci_incendio_2002_2023"
description: "Capa vectorial geonode:videci_incendio_2002_2023 de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/metadata.json"
    title: "Metadatos de geonode:videci_incendio_2002_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "videci_incendio_2002_2023"
    alt_label:
      - "geonode:videci_incendio_2002_2023"
      - "geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 282527
      sha256: "5e64a0a1933d52c5d90d62a4ecdac3cec50ab5fb2c3354853a192f5cac73948c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 976980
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63722, -22.88463, -57.53139, -9.645199]
---

# videci_incendio_2002_2023

Capa vectorial geonode:videci_incendio_2002_2023 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:videci_incendio_2002_2023`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 391
- **Extensión WGS84:** `[-69.63722, -22.88463, -57.53139, -9.645199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_videci_incendio_2002_2023`).
[^metadata]: Metadatos de geonode:videci_incendio_2002_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_videci_incendio_2002_2023/datapackage.json`).
