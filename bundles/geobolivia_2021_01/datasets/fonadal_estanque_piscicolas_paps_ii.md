---
type: "Dataset"
title: "Estanques Piscícolas PAPS II- Trópico de Cochabamba 2017"
description: "Localización de 662 estanques piscícolas del Apoyo Presupuestario Sectorial PAPS II, información obtenida del Fondo Nacional de Desarrollo Integral - FONADIN."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/fonadal.estanque_piscicolas_paps_II"
    title: "Ítem archivado en Archive.org (fonadal.estanque_piscicolas_paps_II)"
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
      es: "Estanques Piscícolas PAPS II- Trópico de Cochabamba 2017"
    alt_label:
      - "fonadal:estanque_piscicolas_paps_II"
      - "fonadal.estanque_piscicolas_paps_II"
  distributions:
    - ref: "https://archive.org/download/fonadal.estanque_piscicolas_paps_II/fonadal:estanque_piscicolas_paps_II.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 282412
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estanques Piscícolas PAPS II- Trópico de Cochabamba 2017

Localización de 662 estanques piscícolas del Apoyo Presupuestario Sectorial PAPS II, información obtenida del Fondo Nacional de Desarrollo Integral - FONADIN.

## Ficha técnica

- **Capa original:** `fonadal:estanque_piscicolas_paps_II`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`fonadal.estanque_piscicolas_paps_II`](https://archive.org/details/fonadal.estanque_piscicolas_paps_II)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (fonadal.estanque_piscicolas_paps_II) (`https://archive.org/details/fonadal.estanque_piscicolas_paps_II`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
