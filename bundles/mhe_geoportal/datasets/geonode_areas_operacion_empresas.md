---
type: "Dataset"
title: "areas_operacion_empresas"
description: "Capa vectorial geonode:areas_operacion_empresas de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areas_operacion_empresas"
    alt_label:
      - "geonode:areas_operacion_empresas"
      - "geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3191440
      sha256: "91d7f4e0adf26ff690d75a5e8fe71fd316a02ed27cc11455365b22f019cb4c3f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7030808
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 977525
      sha256: "65855a9b8e3af64849e47c2e284bdce064cc5d4cd7dd0704e4bcd938ee7f65dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870911, -57.703625, -10.501822]
---

# areas_operacion_empresas

Capa vectorial geonode:areas_operacion_empresas de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 240
- **Extensión WGS84:** `[-69.537162, -22.870911, -57.703625, -10.501822]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_areas_operacion_empresas`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_operacion_empresas/datapackage.json`).
