---
type: "Dataset"
title: "OAC_RISK_ROCHA Inundacion ZHRA"
description: "Capa vectorial c_bo_oac:ROCHA_RInundacion_ZHRA de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/metadata.json"
    title: "Metadatos de c_bo_oac:ROCHA_RInundacion_ZHRA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_RISK_ROCHA Inundacion ZHRA"
    alt_label:
      - "c_bo_oac:ROCHA_RInundacion_ZHRA"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16559
      sha256: "ebde20b2d443bbd5c328738bc3b32cf77221277108247c1882626ecb6da9f7e8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21761
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20892
      sha256: "8cb8766038793d355de5aac746dfe120a82341bc6f49e98b774d8259b752a772"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.32407, -17.620991, -65.789464, -17.407461]
---

# OAC_RISK_ROCHA Inundacion ZHRA

Capa vectorial c_bo_oac:ROCHA_RInundacion_ZHRA de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:ROCHA_RInundacion_ZHRA`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-66.32407, -17.620991, -65.789464, -17.407461]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacion_zhra`).
[^metadata]: Metadatos de c_bo_oac:ROCHA_RInundacion_ZHRA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacion_zhra/datapackage.json`).
