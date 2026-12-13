---
type: "Dataset"
title: "OMVS_SW_MGB_SENEGAL_90_Drainage"
description: "Capa vectorial omvs:SENEGAL_90_Drainage de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/metadata.json"
    title: "Metadatos de omvs:SENEGAL_90_Drainage en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_MGB_SENEGAL_90_Drainage"
    alt_label:
      - "omvs:SENEGAL_90_Drainage"
      - "geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 670246
      sha256: "91c539eb327e1cc5dc2ca730c30b566d1307cb7e5995dc285b94a6539c1a0fb1"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5987122
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 266382
      sha256: "e9296cac8ae4d0fbb1c4ec6c0c98f091fde26a8fc75371c3b8ccacf0e7e6826d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.47, 10.504994, -6.479164, 17.911663]
---

# OMVS_SW_MGB_SENEGAL_90_Drainage

Capa vectorial omvs:SENEGAL_90_Drainage de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:SENEGAL_90_Drainage`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2209
- **Extensión WGS84:** `[-16.47, 10.504994, -6.479164, 17.911663]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_senegal_90_drainage`).
[^metadata]: Metadatos de omvs:SENEGAL_90_Drainage en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_senegal_90_drainage/datapackage.json`).
