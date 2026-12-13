---
type: "Dataset"
title: "CAF_8_Tunel_RoR"
description: "Capa vectorial geonode:CAF_8_Tunel_RoR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/metadata.json"
    title: "Metadatos de geonode:CAF_8_Tunel_RoR en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CAF_8_Tunel_RoR"
    alt_label:
      - "geonode:CAF_8_Tunel_RoR"
      - "geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28387
      sha256: "1595630515ce2e671d084c4b762bd66f1ccc67928603ed6101447a8fb1ad5c6f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 79061
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41292
      sha256: "0fdbc9a20617aecc9aae6de598969c5b6a841c7d96be7c51ef56257af847538e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.10625, -22.223338, -63.529677, -13.756806]
---

# CAF_8_Tunel_RoR

Capa vectorial geonode:CAF_8_Tunel_RoR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CAF_8_Tunel_RoR`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 147
- **Extensión WGS84:** `[-69.10625, -22.223338, -63.529677, -13.756806]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_8_tunel_ror`).
[^metadata]: Metadatos de geonode:CAF_8_Tunel_RoR en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_8_tunel_ror/datapackage.json`).
