---
type: "Dataset"
title: "Subestaciones eléctricas de Bolivia, 2020"
description: "muestra la distribución espacial de subestaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de c…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones_2020"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.subestaciones_2020)"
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
      es: "Subestaciones eléctricas de Bolivia, 2020"
    alt_label:
      - "autoridadelectricidad:subestaciones_2020"
      - "geobolivia_autoridadelectricidad.subestaciones_2020"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.subestaciones_2020/autoridadelectricidad:subestaciones_2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 118280
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Subestaciones eléctricas de Bolivia, 2020

muestra la distribución espacial de subestaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos actualizados a marzo de 2020.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:subestaciones_2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.subestaciones_2020`](https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones_2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.subestaciones_2020) (`https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones_2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
