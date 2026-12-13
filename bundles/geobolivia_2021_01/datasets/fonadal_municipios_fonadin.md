---
type: "Dataset"
title: "Municipios de intervención FONADIN, Bolivia 2020"
description: "muestra todos los municipios donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), en base a diferentes contenidos PACS II y APS-SA, abarcando 5 departamentos: La Paz Cochabamba, Oruro, Potosí y Chuquisaca. Información obtenida del FONADIN a diciembre del 2020"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fonadal.Municipios_Fonadin"
    title: "Ítem archivado en Archive.org (geobolivia_fonadal.Municipios_Fonadin)"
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
      es: "Municipios de intervención FONADIN, Bolivia 2020"
    alt_label:
      - "fonadal:Municipios_Fonadin"
      - "geobolivia_fonadal.Municipios_Fonadin"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fonadal.Municipios_Fonadin/fonadal:Municipios_Fonadin.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2902214
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios de intervención FONADIN, Bolivia 2020

muestra todos los municipios donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), en base a diferentes contenidos PACS II y APS-SA, abarcando 5 departamentos: La Paz Cochabamba, Oruro, Potosí y Chuquisaca. Información obtenida del FONADIN a diciembre del 2020

## Ficha técnica

- **Capa original:** `fonadal:Municipios_Fonadin`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fonadal.Municipios_Fonadin`](https://archive.org/details/geobolivia_fonadal.Municipios_Fonadin)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fonadal.Municipios_Fonadin) (`https://archive.org/details/geobolivia_fonadal.Municipios_Fonadin`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
