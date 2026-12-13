---
type: "Dataset"
title: "Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001"
description: "Porcentaje de Mujeres en Edad Fértil (MEF) que tuvieron hijos los últimos cinco años y su parto fue atendido por personal de salud calificado (Médico, enfermera y/o auxiliar de enfermería)."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/metadata.json"
    title: "Metadatos de CENSO_2001_E:Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001"
    alt_label:
      - "CENSO_2001_E:Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001"
      - "geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8049248
      sha256: "7a5bf03a7bd11e888641269313e05ec37a09e7f65c945094a665e2186aa641a2"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26419670
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1869538
      sha256: "d8c1fc80567c1f098acd7418bdb350c23b03dad90f01d84b653f185ff062d244"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001

Porcentaje de Mujeres en Edad Fértil (MEF) que tuvieron hijos los últimos cinco años y su parto fue atendido por personal de salud calificado (Médico, enfermera y/o auxiliar de enfermería).

## Ficha técnica

- **Capa original:** `CENSO_2001_E:Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_7b84871dc071`).
[^metadata]: Metadatos de CENSO_2001_E:Porcentaje de Mujeres en Edad Fértil Cuyo Parto fue atendido por Personal de Salud Calificado según Municipio 2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2001/datapackage.json`).
