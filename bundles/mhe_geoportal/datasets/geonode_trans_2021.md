---
type: "Dataset"
title: "Trans_2021"
description: "Capa vectorial geonode:Trans_2021 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trans_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trans_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_2021/metadata.json"
    title: "Metadatos de geonode:Trans_2021 en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trans_2021"
    alt_label:
      - "geonode:Trans_2021"
      - "geodatosbolivia_mhe_geoportal_geonode_trans_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trans_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2449445
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trans_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16369291
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Trans_2021

Capa vectorial geonode:Trans_2021 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Trans_2021`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_trans_2021`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trans_2021)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80935

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trans_2021) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trans_2021`).
[^metadata]: Metadatos de geonode:Trans_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_2021/metadata.json`).
