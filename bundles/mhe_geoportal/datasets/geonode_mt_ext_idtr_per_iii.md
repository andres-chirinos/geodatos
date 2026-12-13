---
type: "Dataset"
title: "MT_EXT_IDTR_PER_III"
description: "Capa vectorial geonode:MT_EXT_IDTR_PER_III de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/metadata.json"
    title: "Metadatos de geonode:MT_EXT_IDTR_PER_III en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MT_EXT_IDTR_PER_III"
    alt_label:
      - "geonode:MT_EXT_IDTR_PER_III"
      - "geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 437842
      sha256: "eedd8a1bfb9da051df340b4fe200cff34e36cbf55dd5d3afca1684663f65ca3d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1390023
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 204344
      sha256: "d9907ea6500a2319ea23a2e41e52870390883811f6ec438c3e7abe1ef616b7e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.299621, -22.068774, -58.25442, -10.424847]
---

# MT_EXT_IDTR_PER_III

Capa vectorial geonode:MT_EXT_IDTR_PER_III de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MT_EXT_IDTR_PER_III`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1806
- **Extensión WGS84:** `[-69.299621, -22.068774, -58.25442, -10.424847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_ext_idtr_per_iii`).
[^metadata]: Metadatos de geonode:MT_EXT_IDTR_PER_III en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_ext_idtr_per_iii/datapackage.json`).
