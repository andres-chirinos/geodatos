---
type: "Dataset"
title: "OMVS_SW_MGB_SENEGAL_90_CATCHMENT"
description: "Capa vectorial omvs:SENEGAL_90_CATCHMENT de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/metadata.json"
    title: "Metadatos de omvs:SENEGAL_90_CATCHMENT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_MGB_SENEGAL_90_CATCHMENT"
    alt_label:
      - "omvs:SENEGAL_90_CATCHMENT"
      - "geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6852169
      sha256: "92d1b279cf6034111f83024ed08aa25a2ff6471647e19c12bbf1e240fa4fc02a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 68402662
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2332341
      sha256: "0230e3d93defd3bbcf69fc300b132bb67ad55bf990d8aecc25fc4b19f9bd8286"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.567083, 10.356244, -6.162913, 18.47708]
---

# OMVS_SW_MGB_SENEGAL_90_CATCHMENT

Capa vectorial omvs:SENEGAL_90_CATCHMENT de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:SENEGAL_90_CATCHMENT`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2209
- **Extensión WGS84:** `[-16.567083, 10.356244, -6.162913, 18.47708]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_senegal_90_catchment`).
[^metadata]: Metadatos de omvs:SENEGAL_90_CATCHMENT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_catchment/datapackage.json`).
