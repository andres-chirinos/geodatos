---
type: "Dataset"
title: "AD_204_Etablissement Public Territorial"
description: "Capa vectorial c_spea:orgareg_204 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_204"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_204)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/metadata.json"
    title: "Metadatos de c_spea:orgareg_204 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-09T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AD_204_Etablissement Public Territorial"
    alt_label:
      - "c_spea:orgareg_204"
      - "geodatosbolivia_mmaya_oieau_c_spea_orgareg_204"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_204/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 438272
      sha256: "afcbef13e7b42a57f6662677a65cc8f498b201dc618bb78d7106339cf65031aa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_204/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1150286
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_204/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1064804
      sha256: "31f6d3de70018b7c089cb7f94b33c7ee834fe4703f41a0132e9e3ff2002a55bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [2.145719, 48.6461, 2.615682, 49.012332]
---

# AD_204_Etablissement Public Territorial

Capa vectorial c_spea:orgareg_204 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:orgareg_204`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_orgareg_204`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_204)[^archive]
- **Fecha de archivado:** `2026-09-09`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[2.145719, 48.6461, 2.615682, 49.012332]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_204) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_204`).
[^metadata]: Metadatos de c_spea:orgareg_204 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_204/datapackage.json`).
