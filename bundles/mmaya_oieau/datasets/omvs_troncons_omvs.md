---
type: "Dataset"
title: "OMVS_SW_Troncons prelevements"
description: "Capa vectorial omvs:troncons_omvs de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_troncons_omvs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_troncons_omvs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/metadata.json"
    title: "Metadatos de omvs:troncons_omvs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_Troncons prelevements"
    alt_label:
      - "omvs:troncons_omvs"
      - "geodatosbolivia_mmaya_oieau_omvs_troncons_omvs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_troncons_omvs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15052
      sha256: "7965d171d4124a394223d87d7e5d52d28f6250dbbd3af46df130916d3b63f34d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_troncons_omvs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 81432
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_troncons_omvs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35050
      sha256: "6aac68151422cd48334f685d179b4fe071844d075ac627de849ed9a396a6930d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.46875, 10.547917, -9.28125, 16.689583]
---

# OMVS_SW_Troncons prelevements

Capa vectorial omvs:troncons_omvs de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:troncons_omvs`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_troncons_omvs`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_troncons_omvs)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 37
- **Extensión WGS84:** `[-16.46875, 10.547917, -9.28125, 16.689583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_troncons_omvs) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_troncons_omvs`).
[^metadata]: Metadatos de omvs:troncons_omvs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_troncons_omvs/datapackage.json`).
