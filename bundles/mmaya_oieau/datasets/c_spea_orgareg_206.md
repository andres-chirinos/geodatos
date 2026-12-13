---
type: "Dataset"
title: "AD_Metropole"
description: "Capa vectorial c_spea:orgareg_206 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_206"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_206)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/metadata.json"
    title: "Metadatos de c_spea:orgareg_206 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AD_Metropole"
    alt_label:
      - "c_spea:orgareg_206"
      - "geodatosbolivia_mmaya_oieau_c_spea_orgareg_206"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_206/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 590296
      sha256: "d496ad60a2c87ea34d447937708eaa3c1b9389d6a90355e7b2bf211b17bd4a30"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_206/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1058102
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_206/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70433
      sha256: "a40dbc01136882f39e0edb46c95bd9cd6c502b046bddc4a192c42b409d64ed42"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [6.786349, 43.641895, 7.433477, 44.361287]
---

# AD_Metropole

Capa vectorial c_spea:orgareg_206 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:orgareg_206`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_orgareg_206`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_206)[^archive]
- **Fecha de archivado:** `2026-05-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[6.786349, 43.641895, 7.433477, 44.361287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_206) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_206`).
[^metadata]: Metadatos de c_spea:orgareg_206 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_206/datapackage.json`).
