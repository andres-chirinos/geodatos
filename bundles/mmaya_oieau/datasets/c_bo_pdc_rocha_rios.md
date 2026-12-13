---
type: "Dataset"
title: "BO_SW_PDC_Rocha_rios"
description: "Capa vectorial c_bo:PDC_Rocha_rios de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/metadata.json"
    title: "Metadatos de c_bo:PDC_Rocha_rios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_SW_PDC_Rocha_rios"
    alt_label:
      - "c_bo:PDC_Rocha_rios"
      - "geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2490384
      sha256: "ac4af9172f04a0c5d4e6df15f6befca903eddf6682a9a8887cf46fae5c2fd53a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5778415
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 390092
      sha256: "1273a1aeb496b344da3b5d38edf4c900b6e4d01d09e4e06360602e042c065295"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.528683, -17.863101, -65.589138, -17.233868]
---

# BO_SW_PDC_Rocha_rios

Capa vectorial c_bo:PDC_Rocha_rios de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:PDC_Rocha_rios`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 935
- **Extensión WGS84:** `[-66.528683, -17.863101, -65.589138, -17.233868]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_rios`).
[^metadata]: Metadatos de c_bo:PDC_Rocha_rios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_rios/datapackage.json`).
