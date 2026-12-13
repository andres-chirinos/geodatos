---
type: "Dataset"
title: "CCTT_minired"
description: "Capa vectorial geonode:CCTT_minired de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cctt_minired"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cctt_minired)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/metadata.json"
    title: "Metadatos de geonode:CCTT_minired en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CCTT_minired"
    alt_label:
      - "geonode:CCTT_minired"
      - "geodatosbolivia_mhe_geoportal_geonode_cctt_minired"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cctt_minired/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3055
      sha256: "ad242b69e7d72126463e3ec963d7f56d993cb335eb9347b07737acbb52079599"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cctt_minired/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4391
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cctt_minired/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18787
      sha256: "3d4ec3e00d2b2ea6a9cbcaf4762f4c60f633c85ca633d34c09cefa7303a1b85a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.473052, -17.483051, -60.565833, -10.330324]
---

# CCTT_minired

Capa vectorial geonode:CCTT_minired de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CCTT_minired`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_cctt_minired`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cctt_minired)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.473052, -17.483051, -60.565833, -10.330324]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cctt_minired) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cctt_minired`).
[^metadata]: Metadatos de geonode:CCTT_minired en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_minired/datapackage.json`).
