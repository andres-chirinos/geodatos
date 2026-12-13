---
type: "Dataset"
title: "mining_center"
description: "Capa vectorial bo_satd_katari:mining_center de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/metadata.json"
    title: "Metadatos de bo_satd_katari:mining_center en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mining_center"
    alt_label:
      - "bo_satd_katari:mining_center"
      - "geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9727
      sha256: "84d00242fafb6775d16f7abff4a5b11efe4b2456c4f081e184229bea01363bec"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34053
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34636
      sha256: "d6d80dd682bf381126f1f8abbde2bcc52d3015a65ea0ecc885bfe9c51d5a260d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.091079, -17.015607, -68.065923, -16.048225]
---

# mining_center

Capa vectorial bo_satd_katari:mining_center de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bo_satd_katari:mining_center`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center`](https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 58
- **Extensión WGS84:** `[-69.091079, -17.015607, -68.065923, -16.048225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_mining_center`).
[^metadata]: Metadatos de bo_satd_katari:mining_center en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_mining_center/datapackage.json`).
