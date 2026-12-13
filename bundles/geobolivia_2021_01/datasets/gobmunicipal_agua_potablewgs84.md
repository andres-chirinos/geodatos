---
type: "Dataset"
title: "Mapa de Cobertura de Agua Potable en el Área Urbana del Municipio de La Paz"
description: "Datos de acuerdo a información proporcionada por la Empresa Pública Social de Agua y Saneamiento (EPSAS), que toma en cuenta tanto a las redes de alta presión, diámetros mayores de distribución de diferentes diámetros que están en operación, tomado como referencia el año 2012. Elaborado por Oficial…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.agua_potablewgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.agua_potablewgs84)"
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
      es: "Mapa de Cobertura de Agua Potable en el Área Urbana del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:agua_potablewgs84"
      - "geobolivia_GobMunicipal.agua_potablewgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.agua_potablewgs84/GobMunicipal:agua_potablewgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 342774
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Cobertura de Agua Potable en el Área Urbana del Municipio de La Paz

Datos de acuerdo a información proporcionada por la Empresa Pública Social de Agua y Saneamiento (EPSAS), que toma en cuenta tanto a las redes de alta presión, diámetros mayores de distribución de diferentes diámetros que están en operación, tomado como referencia el año 2012. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:agua_potablewgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.agua_potablewgs84`](https://archive.org/details/geobolivia_GobMunicipal.agua_potablewgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.agua_potablewgs84) (`https://archive.org/details/geobolivia_GobMunicipal.agua_potablewgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
