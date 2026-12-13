---
type: "Dataset"
title: "Plantas de Generación Eléctrica Bolivia, 2020"
description: "representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.planta_generacion_2020"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.planta_generacion_2020)"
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
      es: "Plantas de Generación Eléctrica Bolivia, 2020"
    alt_label:
      - "autoridadelectricidad:planta_generacion_2020"
      - "geobolivia_autoridadelectricidad.planta_generacion_2020"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.planta_generacion_2020/autoridadelectricidad:planta_generacion_2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46988
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plantas de Generación Eléctrica Bolivia, 2020

representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.500.000.datos actualizados a marzo del año 2020.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:planta_generacion_2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.planta_generacion_2020`](https://archive.org/details/geobolivia_autoridadelectricidad.planta_generacion_2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.planta_generacion_2020) (`https://archive.org/details/geobolivia_autoridadelectricidad.planta_generacion_2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
