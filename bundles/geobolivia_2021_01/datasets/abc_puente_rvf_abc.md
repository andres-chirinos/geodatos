---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia, 2020"
description: "Se muestra los puentes que forman parte de la red vial fundamental del país, aproximadamente son 776 puentes, la longitud y ancho esta en metros, se menciona el nombre del puente. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Técnic…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abc.Puente_RVF_ABC"
    title: "Ítem archivado en Archive.org (geobolivia_abc.Puente_RVF_ABC)"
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
      es: "Puentes de la Red Vial Fundamental de Bolivia, 2020"
    alt_label:
      - "abc:Puente_RVF_ABC"
      - "geobolivia_abc.Puente_RVF_ABC"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abc.Puente_RVF_ABC/abc:Puente_RVF_ABC.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 213133
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puentes de la Red Vial Fundamental de Bolivia, 2020

Se muestra los puentes que forman parte de la red vial fundamental del país, aproximadamente son 776 puentes, la longitud y ancho esta en metros, se menciona el nombre del puente. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Técnica, actualizado hasta diciembre del 2020.

## Ficha técnica

- **Capa original:** `abc:Puente_RVF_ABC`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abc.Puente_RVF_ABC`](https://archive.org/details/geobolivia_abc.Puente_RVF_ABC)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abc.Puente_RVF_ABC) (`https://archive.org/details/geobolivia_abc.Puente_RVF_ABC`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
