---
type: "Dataset"
title: "Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8055024
      sha256: "57a3daa6e25dba2db81bf6920f78e8d36735b10ece5eff5c7f354a09fcab5531"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26457585
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2055291
      sha256: "60feca0de2735f15a2a54a24cc34df3bf34cd54164f82b5524a9c4fe15be9af6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024

Porcentaje de Mujeres en Edad Fértil (MEF) que tuvieron hijos los últimos cinco años y su parto fue atendido por personal de salud calificado (Médico, enfermera y/o auxiliar de enfermería).

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fu_64e9077c767d`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de mujeres en edad fértil cuyo parto fue atendido por personal de salud calificado según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_mujeres_en_edad_f_rtil_cuyo_parto_fue_atendido_por_personal_de_salud_calificado_seg_n_municipio_2024/datapackage.json`).
