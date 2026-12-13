---
type: "Dataset"
title: "Mapa Ríos del Municipio El Alto 2015"
description: "identifica los principales ríos que se encuentran en el Municipio de El Alto, los ríos que cruzan la ciudad se encuentran en la zona norte (distritos 4, 5, 7, 9, 11 y 13), los cuales nacen al pie de los nevados y corren paralelos hacia el sur. Información obtenida del Altas Geográfico del Municipio…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_rios"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_rios)"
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
      es: "Mapa Ríos del Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_rios"
      - "geobolivia_GobMunicipal.elalto_rios"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_rios/GobMunicipal:elalto_rios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1120094
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Ríos del Municipio El Alto 2015

identifica los principales ríos que se encuentran en el Municipio de El Alto, los ríos que cruzan la ciudad se encuentran en la zona norte (distritos 4, 5, 7, 9, 11 y 13), los cuales nacen al pie de los nevados y corren paralelos hacia el sur. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_rios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_rios`](https://archive.org/details/geobolivia_GobMunicipal.elalto_rios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_rios) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_rios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
