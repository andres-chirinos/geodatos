---
type: "Dataset"
title: "potable_water_demand"
description: "Capa vectorial bo_satd_katari:potable_water_demand de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/metadata.json"
    title: "Metadatos de bo_satd_katari:potable_water_demand en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "potable_water_demand"
    alt_label:
      - "bo_satd_katari:potable_water_demand"
      - "geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24361
      sha256: "de639f210aef44a6ae5223c3890464f828b43bad2adc3cdb4f989ca286f21839"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 132465
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55610
      sha256: "cac764e56cc607152dc5d96cb768f5d4d6f9df322bc242fe7189bb7ede647857"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172444, -17.043834, -68.084812, -16.012852]
---

# potable_water_demand

Capa vectorial bo_satd_katari:potable_water_demand de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bo_satd_katari:potable_water_demand`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand`](https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 247
- **Extensión WGS84:** `[-69.172444, -17.043834, -68.084812, -16.012852]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_potable_water_demand`).
[^metadata]: Metadatos de bo_satd_katari:potable_water_demand en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_potable_water_demand/datapackage.json`).
