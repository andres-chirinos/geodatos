---
type: "Dataset"
title: "FR_AD_Unité administrative"
description: "Capa vectorial c_spea:t_adreg de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_t_adreg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_t_adreg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/metadata.json"
    title: "Metadatos de c_spea:t_adreg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FR_AD_Unité administrative"
    alt_label:
      - "c_spea:t_adreg"
      - "geodatosbolivia_mmaya_oieau_c_spea_t_adreg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_t_adreg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 232203827
      sha256: "1bc19f968ea9758b51160654915dc1142e252191bc4727e0b09d01cdc1157e4a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_t_adreg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 936464719
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_t_adreg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24286578
      sha256: "a127f8b1873698616d5e355d432e2d815939a7105f0a40d721cd783b0c9c082e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-61.809839, -21.389631, 55.836654, 51.089152]
---

# FR_AD_Unité administrative

Capa vectorial c_spea:t_adreg de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:t_adreg`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_t_adreg`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_t_adreg)[^archive]
- **Fecha de archivado:** `2026-04-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36261
- **Extensión WGS84:** `[-61.809839, -21.389631, 55.836654, 51.089152]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_t_adreg) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_t_adreg`).
[^metadata]: Metadatos de c_spea:t_adreg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg/datapackage.json`).
