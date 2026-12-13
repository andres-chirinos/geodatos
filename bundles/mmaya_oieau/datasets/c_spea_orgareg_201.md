---
type: "Dataset"
title: "orgareg_201"
description: "Capa vectorial c_spea:orgareg_201 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_201"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_201)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/metadata.json"
    title: "Metadatos de c_spea:orgareg_201 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "orgareg_201"
    alt_label:
      - "c_spea:orgareg_201"
      - "geodatosbolivia_mmaya_oieau_c_spea_orgareg_201"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_201/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2559559
      sha256: "2fad597903a825d29fd698f3662a1d59c13c4c1cd44556d03be08ea7b4e36dd0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_201/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5069450
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_201/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 219683
      sha256: "0557329fa09b674cae5c223ff4932a1d3d84f7584032c889cf4623863cb5effd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [1.410353, 42.860553, 7.718984, 49.925089]
---

# orgareg_201

Capa vectorial c_spea:orgareg_201 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:orgareg_201`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_orgareg_201`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_201)[^archive]
- **Fecha de archivado:** `2026-05-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[1.410353, 42.860553, 7.718984, 49.925089]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_201) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_201`).
[^metadata]: Metadatos de c_spea:orgareg_201 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_201/datapackage.json`).
