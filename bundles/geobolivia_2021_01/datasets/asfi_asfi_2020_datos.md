---
type: "Dataset"
title: "Localización de Entidades Bancarias en Bolivia, 2020"
description: "muestra la distribución espacial de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro créditos en Bol…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_asfi.ASFI_2020_Datos"
    title: "Ítem archivado en Archive.org (geobolivia_asfi.ASFI_2020_Datos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Entidades Bancarias en Bolivia, 2020"
    alt_label:
      - "asfi:ASFI_2020_Datos"
      - "geobolivia_asfi.ASFI_2020_Datos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_asfi.ASFI_2020_Datos/asfi:ASFI_2020_Datos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5152864
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Entidades Bancarias en Bolivia, 2020

muestra la distribución espacial de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro créditos en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo 2020.

## Ficha técnica

- **Capa original:** `asfi:ASFI_2020_Datos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_asfi.ASFI_2020_Datos`](https://archive.org/details/geobolivia_asfi.ASFI_2020_Datos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_asfi.ASFI_2020_Datos) (`https://archive.org/details/geobolivia_asfi.ASFI_2020_Datos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
