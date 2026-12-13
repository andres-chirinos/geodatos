---
type: "Dataset"
title: "Ferias Municipio El Alto 2015"
description: "Localización de las ferias reguladas por el Gobierno Autónomo Municipal de El Alto, registradas hasta el año 2012, los asentamientos en vía pública (Ferias) en diferentes zonas y distritos, donde existe la compra y venta de todo tipo de productos, es una de las actividades de mayor representación e…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.elalto_ferias"
    title: "Ítem archivado en Archive.org (GobMunicipal.elalto_ferias)"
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
      es: "Ferias Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_ferias"
      - "GobMunicipal.elalto_ferias"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.elalto_ferias/GobMunicipal:elalto_ferias.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40774
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ferias Municipio El Alto 2015

Localización de las ferias reguladas por el Gobierno Autónomo Municipal de El Alto, registradas hasta el año 2012, los asentamientos en vía pública (Ferias) en diferentes zonas y distritos, donde existe la compra y venta de todo tipo de productos, es una de las actividades de mayor representación en cuanto al comercio informal en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_ferias`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.elalto_ferias`](https://archive.org/details/GobMunicipal.elalto_ferias)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.elalto_ferias) (`https://archive.org/details/GobMunicipal.elalto_ferias`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
