---
type: "Dataset"
title: "Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4)"
description: "Cultivo de Girasol Año Agrícola 2012 - 2013 datos correspondientes al Censo Agropecuario 2013"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/metadata.json"
    title: "Metadatos de Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4)"
    alt_label:
      - "Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4)"
      - "geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 481340
      sha256: "9a9328e654895862bfc5b1a4c9291fd9a0d5b6b463fe374a6edb76cd534a1e2e"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9793164
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 248191
      sha256: "590b6e1a02b3f6a9086bf57afe577d91577abdf020e38b856eb29a974eb1116e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.675113, -22.973967, -57.343234, -9.634793]
---

# Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4)

Cultivo de Girasol Año Agrícola 2012 - 2013 datos correspondientes al Censo Agropecuario 2013

## Ficha técnica

- **Capa original:** `Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b`](https://archive.org/details/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6607
- **Extensión WGS84:** `[-69.675113, -22.973967, -57.343234, -9.634793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b) (`https://archive.org/details/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_786bd06d225b`).
[^metadata]: Metadatos de Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 4) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_4/datapackage.json`).
