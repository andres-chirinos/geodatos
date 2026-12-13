---
type: "Dataset"
title: "AAPS_UP_PTAP activo"
description: "Capa vectorial c_bo_aaps:public_ptap de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/metadata.json"
    title: "Metadatos de c_bo_aaps:public_ptap en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AAPS_UP_PTAP activo"
    alt_label:
      - "c_bo_aaps:public_ptap"
      - "geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7063
      sha256: "98c007e6ebdc46eabea888f86a2663e9253b4106cd06a0cc2bed5d33c3b60307"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22593
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23141
      sha256: "ffb131db3606156f3cdd5f0a83e8f90743c566ffe935e04f1fdb39a25a34e640"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.999426, -22.72518, -60.142642, -10.845832]
---

# AAPS_UP_PTAP activo

Capa vectorial c_bo_aaps:public_ptap de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_aaps:public_ptap`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:5355`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-65.999426, -22.72518, -60.142642, -10.845832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap`).
[^metadata]: Metadatos de c_bo_aaps:public_ptap en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap/datapackage.json`).
