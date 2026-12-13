---
type: "Dataset"
title: "a__02_Lin_eje"
description: "Capa vectorial geonode:a__02_Lin_eje de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/metadata.json"
    title: "Metadatos de geonode:a__02_Lin_eje en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "a__02_Lin_eje"
    alt_label:
      - "geonode:a__02_Lin_eje"
      - "geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7593
      sha256: "b7be0bf00e06504f90e7b2e7b962bf3035a256ee03b626250a877d97b9d51338"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7318
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28515
      sha256: "7362a2f9f426a3d43edb13eeef131d9525f522296da6f40bb631005bb291baa0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.421163, -18.064267, -60.967299, -13.77569]
---

# a__02_Lin_eje

Capa vectorial geonode:a__02_Lin_eje de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:a__02_Lin_eje`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.421163, -18.064267, -60.967299, -13.77569]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_02_lin_eje`).
[^metadata]: Metadatos de geonode:a__02_Lin_eje en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_02_lin_eje/datapackage.json`).
