---
type: "Dataset"
title: "emp_tur_base_com"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/metadata.json"
    title: "Metadatos de geonode:emp_tur_base_com en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "emp_tur_base_com"
    alt_label:
      - "geonode:emp_tur_base_com"
      - "geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7202
      sha256: "b1c58e64370d2e1c22aac508571dc885037878499fd85936b7c30fdc7d3f7ebf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12554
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039043, -21.77741, -64.915058, -14.42306]
---

# emp_tur_base_com

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:emp_tur_base_com`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.039043, -21.77741, -64.915058, -14.42306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_emp_tur_base_com`).
[^metadata]: Metadatos de geonode:emp_tur_base_com en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_emp_tur_base_com/datapackage.json`).
