---
type: "Dataset"
title: "Patrimonios de la Humanidad de Bolivia, UNESCO"
description: "Localización de 7 sitios patrimoniales de la humanidad ubicados en Bolivia declarados por la Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura (UNESCO)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_vturismo.Sitios_Patrimoniales_UNESCO"
    title: "Ítem archivado en Archive.org (geobolivia_vturismo.Sitios_Patrimoniales_UNESCO)"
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
      es: "Patrimonios de la Humanidad de Bolivia, UNESCO"
    alt_label:
      - "vturismo:Sitios_Patrimoniales_UNESCO"
      - "geobolivia_vturismo.Sitios_Patrimoniales_UNESCO"
  distributions:
    - ref: "https://archive.org/download/geobolivia_vturismo.Sitios_Patrimoniales_UNESCO/vturismo:Sitios_Patrimoniales_UNESCO.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2974
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Patrimonios de la Humanidad de Bolivia, UNESCO

Localización de 7 sitios patrimoniales de la humanidad ubicados en Bolivia declarados por la Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura (UNESCO)

## Ficha técnica

- **Capa original:** `vturismo:Sitios_Patrimoniales_UNESCO`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_vturismo.Sitios_Patrimoniales_UNESCO`](https://archive.org/details/geobolivia_vturismo.Sitios_Patrimoniales_UNESCO)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_vturismo.Sitios_Patrimoniales_UNESCO) (`https://archive.org/details/geobolivia_vturismo.Sitios_Patrimoniales_UNESCO`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
