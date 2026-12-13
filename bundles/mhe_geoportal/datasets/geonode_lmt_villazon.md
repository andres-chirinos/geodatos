---
type: "Dataset"
title: "LMT_VILLAZON"
description: "Capa vectorial geonode:LMT_VILLAZON de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_villazon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_villazon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/metadata.json"
    title: "Metadatos de geonode:LMT_VILLAZON en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMT_VILLAZON"
    alt_label:
      - "geonode:LMT_VILLAZON"
      - "geodatosbolivia_mhe_geoportal_geonode_lmt_villazon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_villazon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16622
      sha256: "edc6ccbdbfe8d2566125735668d21d10546dc77d0b4a08f9b907389ba319269f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_villazon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50813
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_villazon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37963
      sha256: "3814212b221aadee637fb50ed7879efd922c9759c3c0b27ed6244e11fe6720f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.729078, -22.09935, -65.552881, -21.891846]
---

# LMT_VILLAZON

Capa vectorial geonode:LMT_VILLAZON de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMT_VILLAZON`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmt_villazon`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_villazon)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 120
- **Extensión WGS84:** `[-65.729078, -22.09935, -65.552881, -21.891846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_villazon) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_villazon`).
[^metadata]: Metadatos de geonode:LMT_VILLAZON en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_villazon/datapackage.json`).
