---
type: "Dataset"
title: "OAC_INFR_Reseaux_eau"
description: "Capa vectorial c_bo_oac:Red_agua de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/metadata.json"
    title: "Metadatos de c_bo_oac:Red_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_INFR_Reseaux_eau"
    alt_label:
      - "c_bo_oac:Red_agua"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 944240
      sha256: "7fe74bcf3a5118bf69ff4b609070308c42c5913439fce2de4efa9c6d9169aa1f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4712379
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 554704
      sha256: "6b92b60e8b1d4b68d8635a7b27eb34ea6ffe11625047f655cd930f43507355cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.37337, -17.486563, -65.998056, -17.317]
---

# OAC_INFR_Reseaux_eau

Capa vectorial c_bo_oac:Red_agua de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:Red_agua`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16894
- **Extensión WGS84:** `[-66.37337, -17.486563, -65.998056, -17.317]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_red_agua`).
[^metadata]: Metadatos de c_bo_oac:Red_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_agua/datapackage.json`).
