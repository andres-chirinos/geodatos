---
type: "Dataset"
title: "BT_EXT_IDTR_PER_III"
description: "Capa vectorial geonode:BT_EXT_IDTR_PER_III de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/metadata.json"
    title: "Metadatos de geonode:BT_EXT_IDTR_PER_III en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BT_EXT_IDTR_PER_III"
    alt_label:
      - "geonode:BT_EXT_IDTR_PER_III"
      - "geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4193918
      sha256: "7492c735883e40499dede817c4c08f4f7466f0bae0c72fafb4e7a078659aa455"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32007081
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 727337
      sha256: "275e31c5f8aec314e724db495c027fc2db06c469d6556773cd2936574e7b5910"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.298976, -22.058993, -58.246937, -10.422165]
---

# BT_EXT_IDTR_PER_III

Capa vectorial geonode:BT_EXT_IDTR_PER_III de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BT_EXT_IDTR_PER_III`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68021
- **Extensión WGS84:** `[-69.298976, -22.058993, -58.246937, -10.422165]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bt_ext_idtr_per_iii`).
[^metadata]: Metadatos de geonode:BT_EXT_IDTR_PER_III en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_ext_idtr_per_iii/datapackage.json`).
