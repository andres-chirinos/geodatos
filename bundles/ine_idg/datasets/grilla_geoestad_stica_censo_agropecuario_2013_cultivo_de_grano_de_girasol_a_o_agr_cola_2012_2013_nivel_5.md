---
type: "Dataset"
title: "Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5)"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/metadata.json"
    title: "Metadatos de Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5)"
    alt_label:
      - "Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5)"
      - "geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3252319
      sha256: "4eb860227ab9724fae7173d614e87848d88bfd1fc1a3d01db7427c8374f19f3b"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85315137
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2513075
      sha256: "73b639c8e8f7a7cf9e4515329a0ecb2c314ad3dcd52e1b26006c03a52e0d3821"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.675113, -22.898254, -57.425447, -9.634793]
---

# Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5)

Cultivo de Girasol Año Agrícola 2012 - 2013 datos correspondientes al Censo Agropecuario 2013

## Ficha técnica

- **Capa original:** `Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83`](https://archive.org/details/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57861
- **Extensión WGS84:** `[-69.675113, -22.898254, -57.425447, -9.634793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83) (`https://archive.org/details/geodatosbolivia_ine_idg_grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_c7a88ce8cd83`).
[^metadata]: Metadatos de Grilla_Geoestadística_Censo_Agropecuario_2013:Cultivo de Grano de Girasol - Año Agrícola 2012 - 2013 (NIVEL - 5) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/grilla_geoestad_stica_censo_agropecuario_2013_cultivo_de_grano_de_girasol_a_o_agr_cola_2012_2013_nivel_5/datapackage.json`).
